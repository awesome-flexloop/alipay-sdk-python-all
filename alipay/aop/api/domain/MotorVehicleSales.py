#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MotorVehicleSales(AlipayModel):
    amount: Optional[str] = None
    buyer_name: Optional[str] = None
    buyer_org_code: Optional[str] = None
    buyer_tax_no: Optional[str] = None
    certificate_no: Optional[str] = None
    engine_no: Optional[str] = None
    factory_model: Optional[str] = None
    import_proof_no: Optional[str] = None
    inspection_no: Optional[str] = None
    machine_no: Optional[str] = None
    origin_place: Optional[str] = None
    passenger_capacity: Optional[str] = None
    payment_voucher_no: Optional[str] = None
    seller_account: Optional[str] = None
    seller_address: Optional[str] = None
    seller_bank: Optional[str] = None
    seller_name: Optional[str] = None
    seller_tax_no: Optional[str] = None
    seller_tel: Optional[str] = None
    tax_amount: Optional[str] = None
    tax_authority: Optional[str] = None
    tax_authority_code: Optional[str] = None
    tax_rate: Optional[str] = None
    tonnage: Optional[str] = None
    total_amount: Optional[str] = None
    vehicle_identification_no: Optional[str] = None
    vehicle_type: Optional[str] = None
    verify_time: Optional[str] = None
