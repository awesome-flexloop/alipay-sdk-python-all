#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SubsidySimpleRequest import SubsidySimpleRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPcreditHuabeiSubsidyConsultModel(AlipayModel):
    subsidy_aggregated_req_models: Optional[List[SubsidySimpleRequest]] = None
