
from jinja2 import Environment, FileSystemLoader
from weasyprint import HTML
import matplotlib.pyplot as plt
import numpy as np
import datetime
import requests

requests.packages.urllib3.disable_warnings() 

import os


def convert_GLOBAL2DICT(global_flags):
    flags = []

    for flag in global_flags:
        vulnerabilities_dict = {
            "name": flag.get_name(),
            "type": flag.get_type(),
            "details": flag.get_detail(),
            "line": flag.get_line(),
            "file": flag.get_file()
        } 
        flags.append(vulnerabilities_dict)

    return flags


def generate_dashboard(count_dict):
    
    plt.style.use('_mpl-gallery-nogrid')

    labels = [k.replace('_count', '') for k, v in count_dict.items() if v > 0]
    values = [v for v in count_dict.values() if v > 0]

    colors = plt.get_cmap('Blues')(np.linspace(0.2, 0.7, len(values)))
    
    fig, ax = plt.subplots(figsize=(0.7, 0.7), subplot_kw=dict(aspect="equal"))
    
    wedges, texts = ax.pie(
        values,
        colors=colors,
        labels=labels,
        labeldistance=1.1,
        startangle=140,
        wedgeprops={
            'linewidth': 1,
            'edgecolor': 'white'
        },
    )

    for t in texts:
        t.set_fontsize(3.5)
        
    centre_circle = plt.Circle((0, 0), 0.50, fc='white')
    fig = plt.gcf()
    fig.gca().add_artist(centre_circle)

    ax.axis('equal')  
    plt.savefig("src/report/images/dashboard.png", bbox_inches='tight', dpi=300)


def set_count(data):
    
    count_dict = {
        'low_count': 0,
        'medium_count': 0,
        'high_count': 0,
        'critical_count': 0
    }
    
    for flag in data['flags']:
        if flag['risk'] == 'Low':
            count_dict['low_count'] += 1
        elif flag['risk'] == 'Medium':
            count_dict['medium_count'] += 1
        elif flag['risk'] == 'High':
            count_dict['high_count'] += 1
        elif flag['risk'] == 'Critical':
            count_dict['critical_count'] += 1   
        else:
            print(f"Unknown risk level for vulnerability: {flag['type']}")
    
    generate_dashboard(count_dict)
    return count_dict


def set_url(vuln_type):
    
    url = "https://cwe-api.mitre.org/api/v1/cwe/weakness/"
    full_url = url + vuln_type

    try:
        response = requests.get(full_url,verify=False) #Check the verify parameter
        response.raise_for_status()  # Raise an error for bad responses (4xx or 5xx)
    except Exception as e:
        print(f"An error occurred while fetching data from the API: {e}")
        return None
    
    return response.json()
    
def set_consequences(weakness):
    consequences = []

    for consequence in weakness.get("CommonConsequences", []):
        impacts = consequence.get("Impact", [])
        scopes = consequence.get("Scope", [])
        note = consequence.get("Note", "")

        consequences.append({
            "impact": ", ".join(impacts) if impacts else "N/A",
            "scope": ", ".join(scopes) if scopes else "N/A",
            "details": note or "No additional details."
        })
        
    return consequences


def set_mitigations(weakness):
    mitigations = []

    for mitigation in weakness.get("PotentialMitigations", []):
        phases = mitigation.get("Phase", [])
        descriptions = mitigation.get("Description", [])

        mitigations.append({
            "phase": ", ".join(phases) if phases else "N/A",
            "scope": ", ".join(descriptions) if descriptions else "N/A",
        })

    return mitigations

    
def set_missing_values(data):
    
    for flag in data['flags']:
        if flag.get('name') == '125':
            flag['risk'] = 'High'
        elif flag.get('name') == '704':
            flag['risk'] = 'Medium'

def add_parameters(data):
    
    for flag in data['flags']:
        response = set_url(flag['name'])
        if response:
            weakness = response["Weaknesses"][0]
            flag['risk'] = weakness.get("LikelihoodOfExploit", "_UNKNOWN*")
            flag['designation'] = weakness.get("Name", "_ERROR*")
            flag['description'] = weakness.get("Description", "N/A")
            flag['affected'] = weakness.get("AffectedResources", "N/A")
            flag['consequences'] =set_consequences(weakness)
            flag['mitigations'] = set_mitigations(weakness)
        
    set_missing_values(data)
    data['count'] = set_count(data)
    if data['flags']:
        data['file'] = data['flags'][0]['file'] if data else "N/A"

def set_data(global_flags):
    
    data = {
        'flags': convert_GLOBAL2DICT(global_flags),
        'total_flags': len(global_flags),
        'date': datetime.datetime.now().strftime("%B %d, %Y"),
        'files': list(set(flag.get_file() for flag in global_flags)),
    }
    
    return data


def generate_pdf(flags):
    
    flag = set_data(flags)
    add_parameters(flag)
    
    base_dir = os.path.dirname(os.path.abspath(__file__))
    env = Environment(loader=FileSystemLoader(base_dir))
    template = env.get_template('report.html')
    html_out = template.render(output=flag)
    HTML(string=html_out, base_url=base_dir).write_pdf("report.pdf")
    
