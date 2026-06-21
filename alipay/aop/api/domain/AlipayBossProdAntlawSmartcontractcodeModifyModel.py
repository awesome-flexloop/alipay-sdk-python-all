#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossProdAntlawSmartcontractcodeModifyModel(AlipayModel):
    biz_code: Optional[str] = None
    contract_no: Optional[str] = None
    request_token: Optional[str] = None
    source_sys: Optional[str] = None
    time_stamp: Optional[str] = None
