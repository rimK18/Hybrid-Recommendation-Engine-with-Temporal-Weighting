# UNIL_Nvidia - Book Recommendation System

![UNIL_Nvidia](06_Resources/Front-Nvidia.png)

## Team Members:
 - Fabio Azevedo
 - Karim Bellamri
 - Guilherme Dinis Caramelo Homem

# Project Description:
This project is part of an academic Data Science and Machine Learning course, focusing on developing a book recommendation system. The primary goal is to predict user preferences based on implicit feedback data, leveraging advanced collaborative filtering and hybrid models.

Through this challenge, we aimed to push the boundaries of traditional recommendation systems by exploring state-of-the-art techniques. This not only enhanced our understanding of machine learning and data preprocessing but also allowed us to simulate a real-world application with a competitive leaderboard submission.

## Objectives:
The objectives of this project are as follows:

  a) Practical Application of Machine Learning and Data Science Techniques:
This project allowed us to apply the theoretical skills acquired throughout the course to a real-world scenario. These skills include data preprocessing, collaborative filtering, matrix factorization, and model evaluation. We explored hybrid recommendation systems by combining user interactions, item metadata, and advanced similarity measures to build robust recommendations.

  b) Simulation of a Real-World Recommendation Challenge:
Our goal was to simulate the development of a recommendation system for library book rentals. We aimed to predict the most relevant books for users based on their past interactions and available book metadata. The challenge involved overcoming sparse data, optimizing for precision, and ensuring scalability for real-world use cases.

Through this project, we demonstrated our ability to design and implement machine learning models, while balancing computational efficiency and performance optimization. The implementation of hybrid approaches, combined with techniques such as matrix factorization and time-based interaction weighting, reflects a comprehensive solution to real-world recommendation problems.

## Methodology:
a) Data Analysis:
 The first step in our project was to analyze and prepare the dataset for the recommendation task. The provided dataset included:

 - interactions_train.csv: Containing user interactions with books over time.
 - items.csv: Metadata about books, such as titles, authors, and subjects.

We applied a thorough Exploratory Data Analysis (EDA) to identify key patterns and challenges:

Dataset Overview:

 - Number of users: 7,838
 - Number of books with interactions: 15,109
 - Total books in the dataset: 15,291
 - Total user-book interactions: 87,047

Visualization:

 - Interaction Heatmap: Displaying sparse interactions between users and books.
 - Interaction Histograms: Showcasing the distribution of interactions per user and per book.

Key Observations:

 - The data was highly sparse, with most users interacting with only a small subset of books.
 - A few popular books dominated interactions, while a significant number of books remained underrepresented.

To address the sparsity, we introduced a time-based weighting for interactions:

 - Older interactions were penalized using a time decay function to prioritize recent user behaviors.

b) Model Exploration
We explored multiple approaches to build the recommendation system, starting with baseline models and advancing to more sophisticated techniques:

Collaborative Filtering Techniques:

 - User-to-User Similarity: Built using cosine similarity on the user-item interaction matrix.
 - Item-to-Item Similarity: Leveraged cosine similarity between books based on user interaction patterns.
 - Time-Weighted Interactions: Enhanced collaborative filtering by incorporating a temporal decay factor to prioritize recent interactions.

Hybrid Models:

Recognizing the limitations of pure collaborative filtering, we introduced hybrid techniques by integrating book metadata.

 - Metadata Integration: Combined book titles, authors, and subjects into a single feature using TF-IDF vectorization.
 - Metadata Similarity: Computed cosine similarity between books based on their metadata.

Matrix Factorization:

To address sparsity and capture latent features, we implemented Singular Value Decomposition (SVD) on the user-item interaction matrix. This method effectively reduced the matrix's dimensionality and improved generalization.

Optimization and Fine-Tuning:

We validated different combinations of similarity measures and fine-tuned hyperparameters to improve the final model's performance. Specifically:

 - Alpha and Beta: Tuned weights for combining user-based, item-based, and metadata-based scores.
 - Precision@10: Used as the evaluation metric during validation to determine the best model configuration.

c) Advancing to the Final Hybrid Model
Our final recommendation system combined the strengths of collaborative filtering, matrix factorization, and metadata-based approaches. Key components included:

 - Item Similarity: Based on user-item interactions.
 - User Similarity: Calculated from normalized user behaviors.
 - Metadata Similarity: Derived from TF-IDF features of book titles and subjects.
 - Hybrid Predictions: A weighted ensemble of item, user, and metadata scores, fine-tuned with the best alpha and beta values.
The hybrid approach was validated locally on a subset of users, and the optimized model was used to generate the final recommendations for Kaggle submission.

d) Tools and Libraries Used
 - Pandas, NumPy: Data manipulation and preprocessing.
 - Scikit-learn: Similarity calculations, matrix factorization, and TF-IDF vectorization.
 - Streamlit: Visualization of user recommendations and interaction histories.

## The Best Model
a) Implementation and Performance:
In our pursuit of building an effective recommendation system, we developed a Hybrid User-Item-Metadata model with SVD, which combined collaborative filtering, metadata features, and matrix factorization techniques. Here's a detailed overview of its implementation and the improvements it brought to our results:

Data Preparation
 - Interaction Matrix: Constructed a sparse matrix of user-book interactions, normalized for magnitude and adjusted using temporal weighting.
 - Metadata Features: Used TF-IDF vectorization on book titles and subjects, creating a dense metadata similarity matrix to complement user and item similarities.
 - Temporal Weighting: Applied a time-decay factor to prioritize recent interactions, which significantly improved model relevance.

Model Components
1. Item-Based Similarity:
 - Leveraged cosine similarity to capture relationships between books based on user interactions.
 - Provided strong predictions for users with interactions focused on a few books.

2. User-Based Similarity:
 - Used cosine similarity to find similar users and recommend books based on shared preferences.
 - Helped address sparsity in user-book interactions.

3.Metadata-Based Similarity:
 - Added contextual information using metadata (e.g., book titles and subjects) to enhance recommendations.

4. Matrix Factorization (SVD):
 - Applied Singular Value Decomposition (SVD) to extract latent features from the interaction matrix, complementing the explicit similarity scores.

5. Hybrid Model:
 - Combined predictions from the above components using weighted parameters:
Final Score = α⋅Item Similarity + β⋅Metadata Similarity + (1−α−β)⋅User Similarity

Performance
The hybrid model delivered substantial improvements in Precision@10 and achieved the best leaderboard score of 0.1653.

|   Metric               |   Value          |
|------------------------|------------------|
| Precision@10           | 0.5469           | 
| Recall@10              | 0.9035           |
| Leaderboard Score      | 0.1653           | 

b) Overfitting Challenges
While the hybrid model achieved strong results, we encountered several challenges during its development, particularly with overfitting:
1. Model Overfitting:
 - Fine-tuning the hyperparameters (e.g., α,β, and 𝑘_SVD) on the training set occasionally led to overfitting.
 - Validation on a separate user split helped mitigate this issue, but the model remained sensitive to minor changes in hyperparameters.

2. Generalization to Unseen Data:
 - While the model performed well locally, differences between the validation and Kaggle leaderboard datasets highlighted gaps in its ability to generalize.

Solutions:
 - Conducted a grid search for optimal hyperparameters using randomized cross-validation.
 - Applied regularization in the SVD component to avoid overfitting on dense regions of the matrix.
 - Introduced a validation set comprising 20% of users, ensuring robust evaluation before submission.

c) Data Augmentation and Enhancements
To address data sparsity and improve the model, we experimented with several augmentation techniques:

Metadata Enrichment
 - Enhanced book metadata by extracting additional information (e.g., categories, descriptions) using TF-IDF vectorization.
 - Improved recommendation quality for books with few user interactions.

Temporal Adjustments
 - Applied various decay rates to evaluate the impact of recency on prediction quality. A decay rate of 0.9 proved most effective in balancing recent and older interactions.

Challenges:
 - Adding metadata features increased computational complexity without always improving accuracy.
 - Some enriched data (e.g., less-relevant metadata) introduced noise into similarity calculations, reducing the model's precision.

d) Future Potential
The hybrid model's performance illustrates the power of combining collaborative filtering, metadata, and matrix factorization. However, there is still room for improvement:
1. Deep Learning Approaches:
 - Introducing neural collaborative filtering or autoencoders could uncover deeper latent features, improving prediction accuracy.

2. Personalized Temporal Decay:
 - Using user-specific decay rates for interactions could better reflect individual preferences over time.

3. Cross-Domain Learning:
Incorporating data from other domains (e.g., movies or music) might help address sparsity and improve recommendations for new users.


# Deliverables:

## Performance Comparison:
|   Technique            |   Precision@10   |   Recall@10   |  
|------------------------|------------------|---------------|  
| User-to-User CF        | 0.5327           | 0.8943        |  
| Item-to-Item CF        | 0.4793           | 0.8088        |  
| Hybrid Model (Base)    | 0.5467           | 0.9021        |  
| Hybrid Optimized Model | 0.5469           | 0.9035        |  

## Conclusion
a) Reflecting on Our Journey with the Hybrid Model
In conclusion, our exploration into advanced recommendation techniques has demonstrated the power of combining collaborative filtering, metadata enrichment, and matrix factorization (SVD). The hybrid model we implemented proved to be the most effective solution for our task, achieving significant improvements over baseline approaches.

Throughout this journey, we encountered several challenges:

 - Sparsity of Data: The dataset had many users with few interactions, making it difficult for simpler collaborative filtering models to generalize effectively.
 - Computational Complexity: Calculating similarity matrices and training SVD models with large interaction matrices required careful optimization.
 - Temporal Dynamics: Incorporating time-decay weighting improved our ability to prioritize recent interactions, resulting in better recommendations.

Our results highlighted the importance of hyperparameter tuning and balancing contributions from user-based, item-based, and metadata-based similarities. Given more time and computational resources, we believe further improvements could be achieved by integrating deep learning techniques or ensemble methods.

b) Kaggle Competition Results

Our participation in the Kaggle competition was marked by both perseverance and strategic decision-making. After multiple submissions and extensive model refinement, we achieved our best score of 0.1660, placing us in the Top 10 on the leaderboard.

![Leaderboard Position](06_Resources/Leaderboard_position.png)

|   Leaderboard Rank     |   	Team Name     |   Score       |  
|------------------------|------------------|---------------|  
|          9             | UNIL_Nvidia      | 0.1660        |  

While our score was close to the best-performing teams, this result reflects the effectiveness of our hybrid model and the robustness of our approach. The competitive nature of the leaderboard underscored the complexity of the task and the skill required to achieve top performance.

c) Submission Streak Achievement
One notable aspect of our journey was our consistent dedication to improvement. We earned the Submission Streak badge on Kaggle, a recognition for being the team with the most submissions during the competition. This achievement reflects our determination to continuously test, refine, and optimize our models.

![Submission Streak Badge](06_Resources/Submission_streak_badge.png)

d) Lessons Learned
This project has been a valuable learning experience, both technically and strategically:

 - Model Complexity vs. Interpretability: Hybrid models, while powerful, require careful balancing of components and hyperparameters.
 - Importance of Validation: Robust cross-validation and grid search were critical for preventing overfitting and ensuring generalization.
 - Continuous Improvement: Iterative experimentation and regular submissions played a key role in our success.

e) Future Directions
To further enhance the model, we propose the following steps:

 1. Deep Learning Approaches: Implement neural collaborative filtering or transformer-based models to uncover deeper user-item relationships.
 2. Adaptive Temporal Decay: Personalize time-decay factors based on user behavior.
 3. Cross-Domain Recommendations: Use data from other domains (e.g., movies, music) to address sparsity and cold-start problems.
 4. Ensemble Methods: Combine predictions from multiple techniques to improve accuracy and diversity.

Final Thoughts
Our project represents a significant achievement in building and optimizing a recommendation system under real-world constraints. The hybrid model we developed has proven to be a robust solution for the task, and our consistent efforts have been recognized both in the leaderboard ranking and through the Submission Streak badge.

This experience has not only enhanced our technical skills but also provided us with insights into the challenges and opportunities in building scalable recommendation systems.

# Video Presentation:
[YouTube video - Book Recommendation System](https://youtu.be/anK3xTddf68)
