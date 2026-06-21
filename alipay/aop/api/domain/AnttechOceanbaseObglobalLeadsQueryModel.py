#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.GetLeadsByLeadsCodeRequest import GetLeadsByLeadsCodeRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechOceanbaseObglobalLeadsQueryModel(AlipayModel):
    describe_leads_request: Optional[GetLeadsByLeadsCodeRequest] = None
