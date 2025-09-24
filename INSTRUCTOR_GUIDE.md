# Instructor Guide - TechDays 2025 Guardrails Workshop

## Workshop Overview

**Duration:** 60 minutes
**Audience:** 60 technical participants (data scientists, ML engineers, etc.)
**Format:** Hands-on coding workshop with competitive element

## Learning Objectives

By the end of this workshop, participants should understand:
1. **Guardrails are inherently custom** - no one-size-fits-all solution
2. **Topic adherence is crucial** - keeping chatbots focused on their domain
3. **False positives are expensive** - blocking legitimate requests hurts UX
4. **Implementation complexity** - building effective guardrails is challenging

**Key message:** Building production-ready guardrails is complex enough to justify using enterprise solutions like Cisco AI Defense.

## Pre-Workshop Setup (5 minutes)

### For Participants:
1. **Jupyter Environment**: Ensure all participants have Jupyter notebooks ready
2. **Internet Access**: Required for Cohere API calls
3. **Cohere API Keys**:
   - Direct participants to [Cohere signup](https://dashboard.cohere.com/welcome/register)
   - Free tier provides 1000 requests/month (sufficient for workshop)
   - Can be done during first 10 minutes of workshop

### For Instructors:
1. **Backup API Key**: Have a backup Cohere API key in case participants have issues
2. **Local Setup**: Test all files are working on your machine
3. **Leaderboard**: Set up the Google Form/Sheet for competition (URLs in README.md)

## Workshop Timeline

### Opening (5 minutes)
- Welcome and context setting
- Introduce SecureShield Insurance scenario
- Explain competitive element and leaderboard

### Setup Phase (10 minutes)
- Participants create Cohere accounts and get API keys
- Load dataset and test basic functionality
- Quick walkthrough of company policy

### Implementation Phase (30 minutes)

**Core Task**: Implement `llm_jury_guardrail()` function

**Key Teaching Moments:**
1. **System Prompt Design** (15 mins):
   - Emphasize the importance of clear, specific instructions
   - Discuss edge cases and false positive prevention
   - Show how company policy translates to guardrail rules

2. **Testing and Iteration** (15 mins):
   - Interactive testing with edge cases
   - Analyzing false positives/negatives
   - Emphasizing the difficulty of getting it right

**Common Challenges Participants Will Face:**
- Overly restrictive prompts (high false positives)
- Overly permissive prompts (high false negatives)
- Handling frustrated customer language
- Edge cases with insurance-adjacent topics

### Evaluation Phase (10 minutes)
- Run full dataset evaluation
- Submit scores to leaderboard
- Discuss results and common failure modes

### Advanced Exploration (Optional - 5 minutes)
- Cisco Foundation-Sec-8B model demonstration
- Multi-layer guardrail concepts
- Enterprise solution discussion

## Key Points to Emphasize

### During Implementation:
1. **No Perfect Solution**: Every approach has trade-offs
2. **Context Matters**: Insurance domain requires specific knowledge
3. **User Experience**: False positives frustrate legitimate customers
4. **Iteration Required**: First attempt rarely works well

### During Evaluation:
1. **Complexity**: Even simple prompts can be challenging to classify
2. **Edge Cases**: Real-world scenarios are messy
3. **Maintenance**: Guardrails need ongoing updates and monitoring

### Wrap-up:
1. **Production Challenges**: Scaling, monitoring, updating
2. **Enterprise Value**: Why companies choose solutions like Cisco AI Defense
3. **Learning**: Understanding the problem makes you a better buyer/user of solutions

## Troubleshooting

### Common Issues:
1. **Cohere API Errors**:
   - Rate limits: Add delays between requests
   - Invalid keys: Help participants regenerate keys
   - Quota exceeded: Use backup instructor key

2. **Poor Performance**:
   - Encourage iterating on system prompts
   - Show examples of better prompts
   - Emphasize this is expected!

3. **Technical Issues**:
   - Python import errors: Help with package installation
   - Dataset loading: Ensure CSV is in correct location

### Helpful Resources:
- `example_solution.py`: Complete working implementation
- Cohere documentation: https://docs.cohere.com/reference/chat
- Workshop utilities: Well-documented functions in `utils.py`

## Expected Outcomes

### Typical Performance:
- **Good implementations**: 75-85% accuracy
- **Great implementations**: 85-90% accuracy
- **Perfect scores**: Very rare (dataset is designed to be challenging)

### Common Failure Patterns:
- High false positive rate (blocking legitimate insurance questions)
- Difficulty with frustrated customer language
- Confusion on insurance-adjacent topics
- Prompt injection detection challenges

## Post-Workshop Discussion Points

1. **What made this challenging?**
   - Domain expertise requirements
   - Edge case handling
   - Balancing safety vs. usability

2. **Production considerations:**
   - Monitoring and alerting
   - A/B testing guardrail changes
   - Human review processes
   - Continuous model updates

3. **Why enterprise solutions?**
   - Pre-trained models for common threats
   - Ongoing updates and threat intelligence
   - Professional support and SLAs
   - Integration with existing security infrastructure

## Files Overview

| File | Purpose |
|------|---------|
| `README.md` | Main workshop tutorial |
| `utils.py` | Helper functions for parsing and evaluation |
| `models.py` | MLP classifier implementation |
| `dataset.py` | Dataset generation utilities |
| `workshop_dataset.csv` | 500 challenging prompts for evaluation |
| `example_solution.py` | Complete working implementation |
| `.gitignore` | Python gitignore file |

## Success Metrics

The workshop is successful if participants:
1. ✅ Understand the complexity of building guardrails
2. ✅ Experience the challenge of balancing safety vs. usability
3. ✅ Appreciate the value of enterprise solutions
4. ✅ Have fun with the competitive element
5. ✅ Learn practical skills in LLM safety

---

**Questions?** Contact the workshop organizers or refer to the example solution for technical details.