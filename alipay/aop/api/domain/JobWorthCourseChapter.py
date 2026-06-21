#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class JobWorthCourseChapter(AlipayModel):
    chapter_no: Optional[str] = None
    content_type: Optional[str] = None
    course_chapter_id: Optional[str] = None
    name: Optional[str] = None
    node_type: Optional[str] = None
    parent_chapter_id: Optional[str] = None
    video_content_id: Optional[str] = None
