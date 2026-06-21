#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EpBranchInfo(AlipayModel):
    branch_cert_no: Optional[str] = None
    branch_name: Optional[str] = None
    registry_agency: Optional[str] = None
