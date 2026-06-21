#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MeasureUnitInfoVO import MeasureUnitInfoVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MeasureInfoVO(AlipayModel):
    percent_unit: Optional[MeasureUnitInfoVO] = None
    template_id: Optional[str] = None
    unit_info: Optional[MeasureUnitInfoVO] = None
