#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalPromoOrderSyncModel(AlipayModel):
    biz_code: Optional[str] = None
    biz_id: Optional[str] = None
    biz_no: Optional[str] = None
    cost_num: Optional[str] = None
    detail_flag: Optional[str] = None
    item_list: Optional[str] = None
    kz_info: Optional[str] = None
    lm_order_id: Optional[str] = None
    main_flag: Optional[str] = None
    main_lm_order_id: Optional[str] = None
    med_benefit_id: Optional[str] = None
    modified_time: Optional[str] = None
    open_id: Optional[str] = None
    order_status: Optional[str] = None
    point_amount: Optional[str] = None
    pre_order_status: Optional[str] = None
    request_id: Optional[str] = None
    tb_order_id: Optional[str] = None
    user_id: Optional[str] = None
