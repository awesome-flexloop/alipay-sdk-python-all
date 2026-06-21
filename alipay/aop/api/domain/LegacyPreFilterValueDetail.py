#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.LegacyPreFilterExtraValueDetail import LegacyPreFilterExtraValueDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LegacyPreFilterValueDetail(AlipayModel):
    distance: Optional[LegacyPreFilterExtraValueDetail] = None
    geo_point: Optional[LegacyPreFilterExtraValueDetail] = None
    value: Optional[LegacyPreFilterExtraValueDetail] = None
