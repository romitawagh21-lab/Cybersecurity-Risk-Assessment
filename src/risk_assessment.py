from datetime import date

while True:
    print("========================================")
    print("   CYBERSECURITY RISK ASSESSMENT TOOL")
    print("========================================")
    print()

    print("Welcome to the Cybersecurity Risk Assessment Tool")
    print("Organization: Vertex Business Solutions")
    print("Project Version: 1.0")
    print("This tool helps identify and assess common cyber risks.")
    print()

    print("Available Cybersecurity Risks:")
    print("1. Phishing - Fake emails/messages trying to steal information")
    print("2. Weak Passwords - Easy-to-guess or reused passwords")
    print("3. Malware - Harmful software that can damage or steal data")
    print("4. Data Leakage - Sensitive information exposed or shared improperly")
    print("5. Unauthorized Access - Someone accessing systems without permission")
    print("6. Unpatched Software - Software missing important security updates")
    print("7. Insecure Wi-Fi - Poorly protected wireless network")
    print("8. Insider Threat - Authorized user misusing access")
    print("9. Lack of Backups - Important data not properly backed up")
    print("10. Social Engineering - Tricking people into unsafe actions")
    print()

    choice = input("Select a risk (1-10): ")

    if choice not in ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10"]:
        print("Invalid risk selection. Please choose a number from 1 to 10.")
        continue

    print()
    print("Assets:")
    print("1. Employee Laptops")
    print("2. Email Accounts")
    print("3. Customer Data")
    print("4. Financial Records")
    print("5. Wi-Fi Network")
    print()

    asset_choice = input("Select the affected asset (1-5): ")

    if asset_choice == "1":
        asset = "Employee Laptops"
    elif asset_choice == "2":
        asset = "Email Accounts"
    elif asset_choice == "3":
        asset = "Customer Data"
    elif asset_choice == "4":
        asset = "Financial Records"
    elif asset_choice == "5":
        asset = "Wi-Fi Network"
    else:
        print("Invalid asset selection. Please choose a number from 1 to 5.")
        continue

    if choice == "1":
        risk = "Phishing"
    elif choice == "2":
        risk = "Weak Passwords"
    elif choice == "3":
        risk = "Malware"
    elif choice == "4":
        risk = "Data Leakage"
    elif choice == "5":
        risk = "Unauthorized Access"
    elif choice == "6":
        risk = "Unpatched Software"
    elif choice == "7":
        risk = "Insecure Wi-Fi"
    elif choice == "8":
        risk = "Insider Threat"
    elif choice == "9":
        risk = "Lack of Backups"
    elif choice == "10":
        risk = "Social Engineering"

    if risk == "Phishing":
        likelihood = 4
        impact = 4
        description = "Fraudulent emails or messages designed to trick users into revealing sensitive information."

    elif risk == "Weak Passwords":
        likelihood = 4
        impact = 4
        description = "Passwords that are easy to guess, reused, or do not follow strong password practices."

    elif risk == "Malware":
        likelihood = 3
        impact = 5
        description = "Malicious software that can damage systems, steal information, or disrupt operations."

    elif risk == "Data Leakage":
        likelihood = 3
        impact = 5
        description = "Unauthorized exposure or sharing of sensitive organizational or customer information."

    elif risk == "Unauthorized Access":
        likelihood = 3
        impact = 5
        description = "Access to systems or information by users who do not have proper authorization."

    elif risk == "Unpatched Software":
        likelihood = 4
        impact = 4
        description = "Software that has not received important security updates or patches, which may leave systems vulnerable to attacks."

    elif risk == "Insecure Wi-Fi":
        likelihood = 3
        impact = 4
        description = "An improperly secured wireless network that may allow unauthorized users to access the organization's network."

    elif risk == "Insider Threat":
        likelihood = 2
        impact = 5
        description = "A security risk caused by an employee or authorized user misusing access to organizational systems or information."

    elif risk == "Lack of Backups":
        likelihood = 3
        impact = 5
        description = "The risk of losing important data because regular and reliable backups are not maintained."

    elif risk == "Social Engineering":
        likelihood = 4
        impact = 4
        description = "Manipulation of employees into revealing sensitive information or performing unsafe actions."

    print()
    print("Risk selected:", risk)
    print("Description:", description)

    risk_score = likelihood * impact

    print()
    print("Risk Score:", risk_score)

    if risk_score <= 4:
        risk_level = "Low"
    elif risk_score <= 9:
        risk_level = "Medium"
    elif risk_score <= 16:
        risk_level = "High"
    else:
        risk_level = "Critical"

    print("Risk Level:", risk_level)

    if risk_level == "Critical":
        priority = "Immediate action required."
    elif risk_level == "High":
        priority = "Action should be taken soon."
    elif risk_level == "Medium":
        priority = "Monitor the risk and apply appropriate controls."
    else:
        priority = "Continue monitoring and maintain existing controls."

    print("Recommended Priority:", priority)

    if risk.lower() == "phishing":
        control = "Security awareness training, email filtering, and Multi-Factor Authentication (MFA)."

    elif risk.lower() == "weak passwords":
        control = "Use strong password policies and enable Multi-Factor Authentication (MFA)."

    elif risk.lower() == "malware":
        control = "Use antivirus/EDR, keep software updated, and avoid suspicious files and links."

    elif risk.lower() == "data leakage":
        control = "Use access controls, data encryption, and employee data-protection training."

    elif risk.lower() == "unauthorized access":
        control = "Use strong authentication, MFA, and role-based access control."

    elif risk.lower() == "unpatched software":
        control = "Enable automatic updates, apply security patches regularly, and maintain an inventory of installed software."

    elif risk.lower() == "insecure wi-fi":
        control = "Use WPA2/WPA3 encryption, strong Wi-Fi passwords, secure router configuration, and separate guest networks."

    elif risk.lower() == "insider threat":
        control = "Use role-based access control, least-privilege access, user activity monitoring, and regular access reviews."

    elif risk.lower() == "lack of backups":
        control = "Perform regular automated backups, store backups securely, and test backup restoration regularly."

    elif risk.lower() == "social engineering":
        control = "Conduct security awareness training, verify unusual requests, and use Multi-Factor Authentication (MFA)."

    print("Recommended Security Control:", control)
    print()

    assessment_date = date.today()

    print("========================================")
    print("           RISK ASSESSMENT RESULT")
    print("========================================")
    print("Assessment Date:", assessment_date)
    print("Risk:", risk)
    print("Asset:", asset)
    print("Likelihood:", likelihood, "/ 5")
    print("Impact:", impact, "/ 5")
    print("Risk Score:", risk_score, "/ 25")
    print("Risk Level:", risk_level)

    if risk_level == "Low":
        level_explanation = "Low risk - continue monitoring."
    elif risk_level == "Medium":
        level_explanation = "Medium risk - review and improve security controls."
    elif risk_level == "High":
        level_explanation = "High risk - security action should be prioritized."
    else:
        level_explanation = "Critical risk - immediate security action is required."

    print("Risk Level Explanation:", level_explanation)
    print("Recommended Priority:", priority)
    print("Security Control:", control)
    print("========================================")
    print("Assessment completed successfully.")

    with open("risk_report.txt", "a") as file:
        file.write("========================================\n")
        file.write("CYBERSECURITY RISK ASSESSMENT REPORT\n")
        file.write("Organization: Vertex Business Solutions\n")
        file.write("Project Version: 1.0\n")
        file.write("Note: Likelihood and impact values are baseline estimates defined by this framework. Organizations may adjust these values based on their specific environment, assets, security controls, and risk conditions.\n")
        file.write("========================================\n")
        file.write(f"Assessment Date: {assessment_date}\n")
        file.write(f"Risk: {risk}\n")
        file.write(f"Asset: {asset}\n")
        file.write(f"Likelihood: {likelihood}/5\n")
        file.write(f"Impact: {impact}/5\n")
        file.write(f"Risk Score: {risk_score}/25\n")
        file.write(f"Risk Level: {risk_level}\n")
        file.write(f"Risk Level Explanation: {level_explanation}\n")
        file.write(f"Recommended Priority: {priority}\n")
        file.write(f"Security Control: {control}\n")
        file.write("========================================\n\n")

    print()
    print("Assessment saved to risk_report.txt")
    print()
    print("Thank you for using the Cybersecurity Risk Assessment Tool!")
    print()

    again = input("Do you want to perform another assessment? (y/n): ")

    if again.lower() != "y":
        print("Exiting the Cybersecurity Risk Assessment Tool.")
        break
