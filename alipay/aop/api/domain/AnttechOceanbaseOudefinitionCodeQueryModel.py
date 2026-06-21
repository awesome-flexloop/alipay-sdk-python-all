#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OuCodeQueryRequest import OuCodeQueryRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechOceanbaseOudefinitionCodeQueryModel(AlipayModel):
    ou_code_query_request: Optional[OuCodeQueryRequest] = None
