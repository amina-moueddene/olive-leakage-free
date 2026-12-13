# Bounding-box annotation rules

The retained images (1394 after merging 9 pixel-identical pairs; 1001/204/189) were annotated in Roboflow. They were imported with their leakage-free partition; the automatic split and augmentations of the tool were not used. Each file name is prefixed with its class and its MD5 hash.

1. **The class of every box is the image-level label**, which the annotator does not change. Only the labeled disease is boxed: healthy organs in a diseased image receive no box. Doubtful images (another disease visible, collage, watermark, no visible symptom) keep their label and are not corrected.
2. **Leaf and fruit diseases:** one tight box encloses each whole affected organ, from tip to base, whatever the number of lesions on it. (Boxing each lesion was tested on the first peacock spot images and abandoned: 20–30 small boxes per image with ambiguous boundaries.) **Olive knot and black scale** are boxed per gall and per insect or colony of touching insects.
3. **Sooty mould and Verticillium wilt** (diffuse symptoms): the box encloses the whole blackened leaf, or the shoot when the coating is continuous, and the whole wilted shoot or leaf group. Wide views of dense foliage, trees or fruit clusters receive one box around the sharp area showing the class.

**External dataset (Uğuz and Uysal, 2021):** one box per leaf, initialised automatically (Otsu threshold on HSV saturation, largest component) and checked in Roboflow; classes `healthy` and `peacock_spot`.

Result: 3200 boxes on 1394 images (2.3 per image); every image has at least one box.
