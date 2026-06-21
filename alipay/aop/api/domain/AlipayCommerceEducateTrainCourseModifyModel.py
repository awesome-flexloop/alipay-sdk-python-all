#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CateInfo import CateInfo
from alipay.aop.api.domain.CourseSKUInfo import CourseSKUInfo
from alipay.aop.api.domain.CourseTagInfo import CourseTagInfo
from alipay.aop.api.domain.ShopMerchantInfo import ShopMerchantInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateTrainCourseModifyModel(AlipayModel):
    biz_type: Optional[str] = None
    brief: Optional[str] = None
    cate_infos: Optional[List[CateInfo]] = None
    course_id: Optional[str] = None
    desc: Optional[str] = None
    merchant_info: Optional[ShopMerchantInfo] = None
    name: Optional[str] = None
    open_time: Optional[str] = None
    out_course_id: Optional[str] = None
    pic: Optional[str] = None
    scene_type: Optional[str] = None
    sku_infos: Optional[List[CourseSKUInfo]] = None
    source_type: Optional[str] = None
    tag_infos: Optional[List[CourseTagInfo]] = None
    url: Optional[str] = None
    video: Optional[str] = None
