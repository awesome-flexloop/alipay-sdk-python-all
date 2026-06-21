#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.VoyagerSegmentOfPassengersInfo import VoyagerSegmentOfPassengersInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoyagerOrderRebookInfo(AlipayModel):
    after_rebook: Optional[List[VoyagerSegmentOfPassengersInfo]] = None
    before_rebook: Optional[List[VoyagerSegmentOfPassengersInfo]] = None
