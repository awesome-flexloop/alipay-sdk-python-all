#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CategoryRequireInfo(AlipayModel):
    business_licence_required: Optional[str] = None
    category_code: Optional[str] = None
    category_name: Optional[str] = None
    category_requirements: Optional[str] = None
    door_photo_required: Optional[str] = None
    special_licence_required: Optional[str] = None
