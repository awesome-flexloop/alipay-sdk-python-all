#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaMerchantContractQuickCreateModel(AlipayModel):
    category_code: Optional[str] = None
    contract_content: Optional[str] = None
    contract_principal_desc: Optional[str] = None
    contract_principal_logo: Optional[str] = None
    coupon_flag: Optional[str] = None
    ext_info: Optional[str] = None
    fufilment_callback_url: Optional[str] = None
    fufilment_cnt: Optional[str] = None
    fufilment_desc: Optional[str] = None
    fufilment_end_time: Optional[str] = None
    fufilment_period_type: Optional[str] = None
    fufilment_start_time: Optional[str] = None
    offer_creater_id: Optional[str] = None
    offer_creater_name: Optional[str] = None
    offer_creater_open_id: Optional[str] = None
    offer_creater_type: Optional[str] = None
    out_biz_no: Optional[str] = None
    out_content_name: Optional[str] = None
    out_content_no: Optional[str] = None
    service_id: Optional[str] = None
    template_no: Optional[str] = None
