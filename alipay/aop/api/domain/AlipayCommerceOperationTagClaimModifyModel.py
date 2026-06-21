#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceOperationTagClaimModifyModel(AlipayModel):
    new_alipay_account: Optional[str] = None
    old_alipay_account: Optional[str] = None
    store_id: Optional[str] = None
    store_id_type: Optional[str] = None
