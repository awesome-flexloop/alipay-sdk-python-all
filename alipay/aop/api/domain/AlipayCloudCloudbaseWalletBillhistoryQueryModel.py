#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudbaseWalletBillhistoryQueryModel(AlipayModel):
    bill_type: Optional[str] = None
    biz_app_id: Optional[str] = None
    biz_env_id: Optional[str] = None
    end_date: Optional[str] = None
    page_index: Optional[str] = None
    page_size: Optional[str] = None
    start_date: Optional[str] = None
