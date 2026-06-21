#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.PrePayOperationInfo import PrePayOperationInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InstallmentInfo(AlipayModel):
    install_count: Optional[str] = None
    operation_list: Optional[PrePayOperationInfo] = None
