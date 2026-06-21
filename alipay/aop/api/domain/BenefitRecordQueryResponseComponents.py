#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BenefitRecordQueryResponseComponent import BenefitRecordQueryResponseComponent
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BenefitRecordQueryResponseComponents(AlipayModel):
    luck_draw_record_query_component: Optional[BenefitRecordQueryResponseComponent] = None
