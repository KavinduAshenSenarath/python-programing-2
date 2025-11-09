import xml.etree.ElementTree as ET

# XML data as a string (corrected version)
xml_data = '''
<vehicles>
    <vehicle>
        <registration_no>CBB1456</registration_no>
        <make>Toyota</make>
        <model>Premio</model>
    </vehicle>
    <vehicle>
        <registration_no>DE2115</registration_no>
        <make>TATA</make>
        <model>Sumo</model>
    </vehicle>
    <vehicle>
        <registration_no>CAR7785</registration_no>
        <make>Kia</make>
        <model>Optima</model>
    </vehicle>
</vehicles>
'''

# Parse XML string
root = ET.fromstring(xml_data)

# Update vehicle with registration_no DE2115
for vehicle in root.findall('vehicle'):
    reg_no = vehicle.find('registration_no').text
    if reg_no == 'DE2115':
        vehicle.find('make').text = 'Nissan'
        vehicle.find('model').text = 'Skyline'

# Print registration numbers of Nissan vehicles
for vehicle in root.findall('vehicle'):
    if vehicle.find('make').text == 'Nissan':
        print(vehicle.find('registration_no').text)
