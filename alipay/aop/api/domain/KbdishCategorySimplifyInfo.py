#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.KbdishCookDetailSimplifyInfo import KbdishCookDetailSimplifyInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KbdishCategorySimplifyInfo(AlipayModel):
    category_name: Optional[str] = None
    dish_list: Optional[List[KbdishCookDetailSimplifyInfo]] = None
    hidden: Optional[str] = None
    label_image: Optional[str] = None
    sort: Optional[str] = None
