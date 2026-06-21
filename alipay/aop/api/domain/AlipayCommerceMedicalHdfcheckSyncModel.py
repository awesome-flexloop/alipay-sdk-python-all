#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SyncStatusItemInfo import SyncStatusItemInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalHdfcheckSyncModel(AlipayModel):
    biz_source: Optional[str] = None
    cancel_reason: Optional[str] = None
    cancel_time: Optional[str] = None
    hdf_apply_no: Optional[str] = None
    item_info_list: Optional[List[SyncStatusItemInfo]] = None
    order_price: Optional[str] = None
    union_apply_no: Optional[str] = None
    union_apply_pay_status: Optional[str] = None
