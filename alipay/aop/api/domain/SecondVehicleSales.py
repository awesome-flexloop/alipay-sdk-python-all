#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SecondVehicleSales(AlipayModel):
    auction_address: Optional[str] = None
    auction_bank_account: Optional[str] = None
    auction_company: Optional[str] = None
    auction_phone: Optional[str] = None
    auction_tax_no: Optional[str] = None
    buyer_address: Optional[str] = None
    buyer_phone: Optional[str] = None
    buyer_unit: Optional[str] = None
    buyer_unit_code: Optional[str] = None
    chassis_no: Optional[str] = None
    factory_model: Optional[str] = None
    license_plate_no: Optional[str] = None
    machine_no: Optional[str] = None
    market_address: Optional[str] = None
    market_bank_account: Optional[str] = None
    market_phone: Optional[str] = None
    market_tax_no: Optional[str] = None
    oil_flag: Optional[str] = None
    registration_cert_no: Optional[str] = None
    second_hand_market: Optional[str] = None
    seller_address: Optional[str] = None
    seller_phone: Optional[str] = None
    seller_unit: Optional[str] = None
    seller_unit_code: Optional[str] = None
    toll_flag: Optional[str] = None
    transfer_location: Optional[str] = None
    vehicle_total_price: Optional[str] = None
    vehicle_type: Optional[str] = None
    verify_time: Optional[str] = None
    zero_rate_flag: Optional[str] = None
