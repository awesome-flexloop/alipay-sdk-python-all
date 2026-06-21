#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.LoadInfoNode import LoadInfoNode
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechBlockchainFinanceEnergyaggrInvitedeclareApplyModel(AlipayModel):
    declare_flag: Optional[str] = None
    product_agreement_code: Optional[str] = None
    sub_invite_id: Optional[str] = None
    target_adjustment: Optional[List[LoadInfoNode]] = None
