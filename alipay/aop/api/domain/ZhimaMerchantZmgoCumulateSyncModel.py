#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AmountTypeSyncData import AmountTypeSyncData
from alipay.aop.api.domain.DiscountTypeSyncData import DiscountTypeSyncData
from alipay.aop.api.domain.TimesTypeSyncData import TimesTypeSyncData
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaMerchantZmgoCumulateSyncModel(AlipayModel):
    agreement_id: Optional[str] = None
    amount_type_sync_data: Optional[AmountTypeSyncData] = None
    biz_action: Optional[str] = None
    biz_time: Optional[str] = None
    data_type: Optional[str] = None
    discount_type_sync_data: Optional[DiscountTypeSyncData] = None
    open_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    provider_pid: Optional[str] = None
    refer_out_biz_no: Optional[str] = None
    sub_biz_action: Optional[str] = None
    times_type_sync_data: Optional[TimesTypeSyncData] = None
    user_id: Optional[str] = None
