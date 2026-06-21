#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ReferenceId import ReferenceId
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechBlockchainDefinSaasAccountBindModel(AlipayModel):
    account_name: Optional[str] = None
    account_no: Optional[str] = None
    category: Optional[str] = None
    inst_id: Optional[str] = None
    offical_name: Optional[str] = None
    offical_number: Optional[str] = None
    out_member_id: Optional[ReferenceId] = None
    platform_member_id: Optional[str] = None
    principal: Optional[str] = None
