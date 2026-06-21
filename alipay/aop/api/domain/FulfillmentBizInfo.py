#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.Advisory import Advisory
from alipay.aop.api.domain.Consultation import Consultation
from alipay.aop.api.domain.Examination import Examination
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FulfillmentBizInfo(AlipayModel):
    advisory: Optional[Advisory] = None
    consultation: Optional[Consultation] = None
    examination: Optional[Examination] = None
