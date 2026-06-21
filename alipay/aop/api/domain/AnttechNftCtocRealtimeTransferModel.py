#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechNftCtocRealtimeTransferModel(AlipayModel):
    asset_on_sale_time: Optional[str] = None
    from_id_no: Optional[str] = None
    from_id_type: Optional[str] = None
    from_partner_id_no: Optional[str] = None
    from_partner_phone_no: Optional[str] = None
    from_partner_register_time: Optional[str] = None
    nft_id: Optional[str] = None
    order_no: Optional[str] = None
    out_client_ip: Optional[str] = None
    pay_channel: Optional[str] = None
    pay_time: Optional[str] = None
    pre_check_id: Optional[str] = None
    to_id_no: Optional[str] = None
    to_id_type: Optional[str] = None
    to_partner_id_no: Optional[str] = None
    to_partner_phone_no: Optional[str] = None
    to_partner_register_time: Optional[str] = None
    trade_cent: Optional[str] = None
    trade_order_no: Optional[str] = None
    verify_confirm_id: Optional[str] = None
