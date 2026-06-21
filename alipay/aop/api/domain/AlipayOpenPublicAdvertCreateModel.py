#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AdvertItem import AdvertItem
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenPublicAdvertCreateModel(AlipayModel):
    advert_items: Optional[List[AdvertItem]] = None
