#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechOceanbaseObglobalSfcloudfeereductionQueryModel(AlipayModel):
    cloud_fee_reduction_id: Optional[str] = None
    salesforce_id: Optional[str] = None
