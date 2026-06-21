#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.LegacyPreFilterValueDetail import LegacyPreFilterValueDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LegacyPreFilterDetail(AlipayModel):
    expression_relationship: Optional[str] = None
    relationship: Optional[str] = None
    retrieved_column_name: Optional[str] = None
    values: Optional[LegacyPreFilterValueDetail] = None
