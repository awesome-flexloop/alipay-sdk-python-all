#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.SubAccountQueryRequest import SubAccountQueryRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechOceanbaseSubaccountQueryModel(AlipayModel):
    sub_account_query_request: Optional[SubAccountQueryRequest] = None
