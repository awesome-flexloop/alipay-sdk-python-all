#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InstallmentMetaInfo import InstallmentMetaInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InstallmentValue(AlipayModel):
    installment_values: Optional[List[InstallmentMetaInfo]] = None
