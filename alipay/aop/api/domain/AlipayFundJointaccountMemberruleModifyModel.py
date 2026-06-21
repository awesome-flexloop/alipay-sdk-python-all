#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.JointAccountMemberList import JointAccountMemberList
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundJointaccountMemberruleModifyModel(AlipayModel):
    account_id: Optional[str] = None
    agreement_no: Optional[str] = None
    biz_scene: Optional[str] = None
    member_list: Optional[JointAccountMemberList] = None
    product_code: Optional[str] = None
