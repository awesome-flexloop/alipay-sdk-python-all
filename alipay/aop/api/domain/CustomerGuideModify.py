#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.VoucherSendGuideModify import VoucherSendGuideModify
from alipay.aop.api.domain.VoucherUseGuideModify import VoucherUseGuideModify
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CustomerGuideModify(AlipayModel):
    mini_app_id: Optional[str] = None
    mini_app_path: Optional[str] = None
    real_shop_ids: Optional[str] = None
    service_codes: Optional[str] = None
    shop_ids: Optional[str] = None
    store_ids: Optional[str] = None
    voucher_send_guide: Optional[VoucherSendGuideModify] = None
    voucher_use_guide: Optional[VoucherUseGuideModify] = None
