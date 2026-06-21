#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoLogisticsExpressOrderModifyModel(AlipayModel):
    accept_type: Optional[str] = None
    courier_alipay_account: Optional[str] = None
    courier_emp_num: Optional[str] = None
    courier_head_img: Optional[str] = None
    courier_id_card: Optional[str] = None
    courier_mobile: Optional[str] = None
    courier_name: Optional[str] = None
    goods_weight: Optional[str] = None
    logis_merch_code: Optional[str] = None
    order_amount: Optional[str] = None
    order_no: Optional[str] = None
    order_status: Optional[str] = None
    product_type_change_reason: Optional[str] = None
    product_type_code: Optional[str] = None
    refuse_code: Optional[str] = None
    refuse_desc: Optional[str] = None
    site_area_code: Optional[str] = None
    site_code: Optional[str] = None
    site_complain_tel: Optional[str] = None
    site_detail_addr: Optional[str] = None
    site_leader_mobile: Optional[str] = None
    site_leader_name: Optional[str] = None
    site_name: Optional[str] = None
    way_bill_no: Optional[str] = None
