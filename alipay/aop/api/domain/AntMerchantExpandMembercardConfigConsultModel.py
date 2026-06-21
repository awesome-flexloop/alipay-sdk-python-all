#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MemberCardSetModifyRequest import MemberCardSetModifyRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandMembercardConfigConsultModel(AlipayModel):
    member_card_set_modify_request: Optional[MemberCardSetModifyRequest] = None
