// Client testimonials, shown with components/Testimonial.astro (one card) and
// components/Testimonials.astro (a section of cards, e.g. planning-with-swk).
// Styles live in /testimonial.css (phase1/public/testimonial.css, copied to the site root).
//
// To add a review, add an entry here. Keep the client's wording exactly; only
// the quote marks and apostrophes are typeset (&rsquo; etc.). Fields:
//   id          stable key, used by hotels.json "client_review"
//   name        how the client is credited ("Cheri K.")
//   stay        hotel or trip the review came from
//   date        month and year, as shown
//   quote       full review of Keith, HTML. Wrap one word in <em> for the italic accent.
//   short       optional excerpt for hotel pages (whole sentences only)
//   hotel_line  optional line about the hotel itself, shown on that hotel's page
//
// No Review or AggregateRating schema for these: Google treats reviews a
// business publishes about itself as self-serving.
export const testimonials = [
  {
    id: 'cheri-k-montage-healdsburg',
    name: 'Cheri K.',
    stay: 'Montage Healdsburg',
    date: 'December 2026',
    quote: 'Keith is <em>amazing</em>. I plan to use him as much as possible. He got us so much more than we could have got on our own. I can&rsquo;t wait to see his other travel options.',
    short: 'Keith is <em>amazing</em>. I plan to use him as much as possible.',
    hotel_line: 'This is such a lovely property and the people make it that much better!',
  },
];

export function testimonial(id) {
  return testimonials.find((t) => t.id === id);
}
