#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateCourseInfoBatchqueryModel(AlipayModel):
    course_id: Optional[str] = None
    course_name: Optional[str] = None
    inst_id: Optional[str] = None
    node_id_list: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    place_id: Optional[str] = None
    semester_id: Optional[str] = None
    teacher_roster_id: Optional[str] = None
