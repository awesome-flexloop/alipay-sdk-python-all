#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ApartmentPicInfo(AlipayModel):
    appearance_pic_list: Optional[str] = None
    function_area_pic_list: Optional[str] = None
    hall_pic_list: Optional[str] = None
    leisure_area_pic_list: Optional[str] = None
