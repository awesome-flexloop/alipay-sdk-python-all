#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.DtBankFirstBindCardGiftInfo import DtBankFirstBindCardGiftInfo
from alipay.aop.api.domain.DtBankVoucherInfo import DtBankVoucherInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DtBankActivityTypeInfo(AlipayModel):
    activity_type: Optional[str] = None
    daily_discount_activity: Optional[str] = None
    first_bind_card_gift_info: Optional[DtBankFirstBindCardGiftInfo] = None
    voucher_info: Optional[DtBankVoucherInfo] = None
