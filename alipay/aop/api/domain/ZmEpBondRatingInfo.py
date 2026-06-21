#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZmEpBondRatingInfo(AlipayModel):
    issuer_name: Optional[str] = None
    rating: Optional[str] = None
    rating_change: Optional[str] = None
    rating_company: Optional[str] = None
    rating_date: Optional[str] = None
    rating_object: Optional[str] = None
    rating_outlook: Optional[str] = None
    rating_type: Optional[str] = None
