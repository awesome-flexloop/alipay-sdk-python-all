#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BenefitRecordQueryComponent import BenefitRecordQueryComponent
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BenefitRecordQueryComponents(AlipayModel):
    luck_draw_record_query_component: Optional[BenefitRecordQueryComponent] = None
