#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CampusCardPicture import CampusCardPicture
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateCampusCardUploadModel(AlipayModel):
    biz_source_from: Optional[str] = None
    campus_card_picture: Optional[str] = None
    card_pictures: Optional[List[CampusCardPicture]] = None
    degree: Optional[str] = None
    enroll_date: Optional[str] = None
    school_name: Optional[str] = None
