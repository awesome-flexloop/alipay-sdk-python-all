#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ApprovalConfigmItemDTO import ApprovalConfigmItemDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcApprovalConfigModifyModel(AlipayModel):
    approval_config_list: Optional[List[ApprovalConfigmItemDTO]] = None
    enterprise_id: Optional[str] = None
    expense_type_sub_category: Optional[str] = None
    payment_type: Optional[str] = None
    scene: Optional[str] = None
