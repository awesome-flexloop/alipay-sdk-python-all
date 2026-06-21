#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AddRentTradeInfo import AddRentTradeInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoMycarRentcarOverseaorderSyncModel(AlipayModel):
    add_rent_trade_list: Optional[AddRentTradeInfo] = None
    applets_service_amount: Optional[str] = None
    applets_service_category: Optional[str] = None
    cancelled_amount: Optional[str] = None
    carlife_vehicle_id: Optional[str] = None
    deposit_amount: Optional[str] = None
    deposit_deduct_amount: Optional[str] = None
    discount_amount: Optional[str] = None
    displacement: Optional[str] = None
    driver_mobile: Optional[str] = None
    driver_name: Optional[str] = None
    driving_distance: Optional[str] = None
    drop_off_address: Optional[str] = None
    drop_off_city_code: Optional[str] = None
    drop_off_city_name: Optional[str] = None
    drop_off_region_code: Optional[str] = None
    drop_off_region_name: Optional[str] = None
    drop_off_store_name: Optional[str] = None
    drop_off_time: Optional[str] = None
    fill_amount: Optional[str] = None
    has_continue_rent: Optional[str] = None
    has_damage: Optional[str] = None
    has_early_give_back: Optional[str] = None
    has_violation: Optional[str] = None
    home_get_and_send: Optional[str] = None
    open_id: Optional[str] = None
    order_status: Optional[str] = None
    other_drop_off: Optional[str] = None
    out_order_no: Optional[str] = None
    out_order_time: Optional[str] = None
    pay_amount: Optional[str] = None
    pay_time: Optional[str] = None
    pick_up_address: Optional[str] = None
    pick_up_city_code: Optional[str] = None
    pick_up_city_name: Optional[str] = None
    pick_up_region_code: Optional[str] = None
    pick_up_region_name: Optional[str] = None
    pick_up_store_name: Optional[str] = None
    pick_up_time: Optional[str] = None
    refund_amount: Optional[str] = None
    refund_reason: Optional[str] = None
    refund_time: Optional[str] = None
    rent_company_name: Optional[str] = None
    store_drop_off_phone: Optional[str] = None
    store_pick_up_phone: Optional[str] = None
    total_amount: Optional[str] = None
    trade_no: Optional[str] = None
    transmission_type: Optional[str] = None
    unit_amount: Optional[str] = None
    user_id: Optional[str] = None
    vehicle_brand_name: Optional[str] = None
    vehicle_plate_no: Optional[str] = None
    vehicle_series_name: Optional[str] = None
    vehicle_show_name: Optional[str] = None
