#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.VcpUniqueInfo import VcpUniqueInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingVoucherBatchqueryModel(AlipayModel):
    biz_codes: Optional[str] = None
    create_end_time: Optional[str] = None
    create_start_time: Optional[str] = None
    freeze_codes: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    product_codes: Optional[str] = None
    sort_type: Optional[str] = None
    status_list: Optional[str] = None
    template_extend_info: Optional[str] = None
    template_ids: Optional[str] = None
    user_info: Optional[VcpUniqueInfo] = None
    voucher_extend_info: Optional[str] = None
