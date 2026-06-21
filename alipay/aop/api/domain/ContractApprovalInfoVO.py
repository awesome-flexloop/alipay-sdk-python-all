#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ContractApprovalInfoVO(AlipayModel):
    file_urls: Optional[str] = None
    node: Optional[str] = None
    operate_time: Optional[str] = None
    operator: Optional[str] = None
    remark: Optional[str] = None
    result: Optional[str] = None
