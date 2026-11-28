import { notFound } from 'next/navigation';

const policies = {
  privacy: {
    title: 'Privacy notice',
    sections: [
      ['Operator', 'Rolewisp is operated by Dhruv Pratap Singh.'],
      ['What Rolewisp stores', 'When you make an account, Rolewisp stores your email and password hash. Your profile, uploaded resume, and profile photo are available through your signed-in account.'],
      ['How your information is used', 'Your profile helps you manage job preferences and receive recommendations. Recommendations use the roles and skills you save in your profile. Rolewisp stores the photo and resume files encrypted.'],
      ['Service providers and international processing', 'Vercel hosts the application and encrypted backups. Neon provides the PostgreSQL database. A hosted Redis service holds short-lived authentication state and abuse-prevention counters. The current deployment includes infrastructure in the United States, so information may be processed outside your country. Optional analytics and social sign-in use the providers described below.'],
      ['Optional analytics', 'If you allow analytics, the Vaya integration sends page paths and referral information and receives normal network request information, such as your IP address. Rolewisp does not pass your profile, resume, account email, or password to this integration. You can decline or withdraw optional analytics on the cookie notice page.'],
      ['Social sign-in and email', 'When a sign-in provider is configured and you choose Google, LinkedIn, or GitHub, we receive the account identifier and email information needed to create or access your account. When email delivery is configured, verification and password-recovery messages use your account email. These integrations are not available until activated.'],
      ['Public employer postings', 'A job you publish is publicly visible with its company, description, location, and application link. Your account email, profile, photo, and resume stay private to your account.'],
      ['Storage and retention', 'Profile details, photos and resume files remain until you replace or delete them, or delete your account. Sessions expire after seven days. Verification and recovery codes expire after fifteen minutes; expired authentication records are removed by scheduled maintenance. Hosted encrypted database backups expire automatically after seven days. Deleted information can remain in a backup until that backup expires. Public job observations and change records may remain after a listing closes.'],
      ['Managing your information', 'You can edit your profile, remove your photo or resume, and delete your account in your workspace. Review any original job site’s privacy terms before applying there.'],
      ['Account deletion and recovery copies', 'Deleting your account removes its private data from the live database and revokes access. Encrypted backup copies can retain that information until their seven-day expiry. Any recovery from a backup must reconcile later account deletions before normal access resumes; this reconciliation is an operator process.'],
      ['Data minimisation', 'Profile fields, professional links, photos and resumes are optional. Do not upload identity documents, financial or medical records, or personal information about other people. Rolewisp does not send resumes or profiles to an AI parsing service.'],
      ['Children’s information', 'Rolewisp does not provide a parental-consent workflow. Do not upload children’s personal information.'],
    ],
  },
  cookies: {
    title: 'Cookie notice',
    sections: [
      ['Session cookie', 'Rolewisp uses a session cookie to keep you signed in. Signing out revokes the session and clears its cookie.'],
      ['Social sign-in cookie', 'When you start social sign-in, a temporary cookie helps connect the callback to the sign-in you started. It expires after ten minutes.'],
      ['Analytics choice', 'Rolewisp stores your analytics preference in the rolewisp_analytics cookie for up to six months. Optional Vaya analytics loads only after you choose Allow analytics. Essential only keeps it off. Browser Do Not Track and Global Privacy Control signals also keep optional analytics off.'],
      ['Optional tracking', 'When allowed, Vaya receives page-view requests including the page path and referrer, along with normal browser network information. Original job sites you visit may use their own cookies and tracking.'],
      ['Managing cookies', 'You can clear browser cookies in your browser settings. Clearing the session cookie across this site means you will need to sign in again.'],
    ],
  },
  terms: {
    title: 'Terms of use',
    sections: [
      ['Operator', 'Rolewisp is operated by Dhruv Pratap Singh.'],
      ['Job listings', 'Rolewisp indexes openings and links to the original posting or application. Check the original site for the current status, requirements, and application instructions.'],
      ['Employer postings', 'Publish roles you are authorized to advertise and provide accurate company, role, and application details. Edit or close your postings when circumstances change.'],
      ['Service use', 'Respect access permissions and request limits. Avoid submitting malicious files, impersonating another person or organization, or using the service to collect private account information.'],
      ['Your account', 'Use your own account and upload only information you are allowed to share. Avoid uploading information belonging to another person.'],
      ['Accuracy and availability', 'Listings can change, close or become unavailable at their original source. Index updates can be delayed or fail. Confirm the role, employer and application instructions on the original site. Rolewisp does not guarantee employment or continuous service availability.'],
      ['Rights in job content', 'Third-party job advertisements and trademarks remain the property of their respective rights holders. Source links identify the publisher; inclusion does not imply endorsement. Submit only employer content you are authorised to publish.'],
      ['Updates to these terms', 'The date on this page identifies the current notice. Review changes before using a newly introduced feature, especially paid services or additional data processing.'],
    ],
  },
  refunds: {
    title: 'Payments and refunds',
    sections: [
      ['Operator', 'Rolewisp is operated by Dhruv Pratap Singh.'],
      ['Current availability', 'Rolewisp does not currently take payments. Plus is unavailable for purchase, and there are no Rolewisp charges to refund.'],
    ],
  },
};

export function generateStaticParams() {
  return Object.keys(policies).map((policy) => ({ policy }));
}

export default async function PolicyPage({ params }: { params: Promise<{ policy: string }> }) {
  const { policy: slug } = await params;
  if (!Object.hasOwn(policies, slug)) notFound();
  const policy = policies[slug as keyof typeof policies];
  return (
    <main className="policy-page">
      <a href="/">Rolewisp home</a>
      <h1>{policy.title}</h1>
      <p>Updated November 28, 2026</p>
      {policy.sections.map(([heading, body]) => (
        <section key={heading}>
          <h2>{heading}</h2>
          <p>{body}</p>
        </section>
      ))}
      <section>
        <h2>Contact</h2>
        <p>For support or questions about this policy, contact <a href="mailto:example@rolewisp.in">example@rolewisp.in</a>.</p>
        <p>This contact address has not yet been verified. Account privacy controls are available in your workspace.</p>
      </section>
    </main>
  );
}
