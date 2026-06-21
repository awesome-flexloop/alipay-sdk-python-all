#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.SubAccountApplyRequest import SubAccountApplyRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechOceanbaseSubaccountApplyModel(AlipayModel):
    sub_account_apply_request: Optional[SubAccountApplyRequest] = None
