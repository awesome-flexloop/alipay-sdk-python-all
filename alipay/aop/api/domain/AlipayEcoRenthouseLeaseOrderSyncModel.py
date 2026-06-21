#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AlipayEcoRenthouseBookInfo import AlipayEcoRenthouseBookInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoRenthouseLeaseOrderSyncModel(AlipayModel):
    attach_file: Optional[str] = None
    begin_date: Optional[str] = None
    book_info: Optional[AlipayEcoRenthouseBookInfo] = None
    card_no: Optional[str] = None
    card_type: Optional[str] = None
    end_date: Optional[str] = None
    flats_tag: Optional[str] = None
    foregift_amount: Optional[str] = None
    free_deposit: Optional[str] = None
    furniture_items: Optional[str] = None
    images: Optional[str] = None
    lease_code: Optional[str] = None
    lease_create_time: Optional[str] = None
    lease_status: Optional[str] = None
    lease_type: Optional[str] = None
    original_lease_code: Optional[str] = None
    other_fee_desc: Optional[str] = None
    pay_type: Optional[str] = None
    rebate_amount: Optional[str] = None
    remark: Optional[str] = None
    renew_lease: Optional[str] = None
    renew_num: Optional[str] = None
    rent_day_desc: Optional[str] = None
    rent_include_fee_desc: Optional[str] = None
    renter_gender: Optional[str] = None
    renter_name: Optional[str] = None
    renter_phone: Optional[str] = None
    room_code: Optional[str] = None
    room_num: Optional[str] = None
    sale_amount: Optional[str] = None
