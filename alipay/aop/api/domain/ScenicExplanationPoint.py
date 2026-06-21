#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ScenicExplanationPoint(AlipayModel):
    duration: Optional[str] = None
    explainer: Optional[str] = None
    explainer_points: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    point_id: Optional[str] = None
    point_name: Optional[str] = None
    price: Optional[str] = None
    story: Optional[str] = None
