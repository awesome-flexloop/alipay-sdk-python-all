#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoRenthouseLeaseStateSyncModel(AlipayModel):
    lease_ca_file: Optional[str] = None
    lease_code: Optional[str] = None
    lease_status: Optional[str] = None
