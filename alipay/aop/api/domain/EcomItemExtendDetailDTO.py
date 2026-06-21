#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.InsOpenVehicleDTO import InsOpenVehicleDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EcomItemExtendDetailDTO(AlipayModel):
    card_type: Optional[str] = None
    card_use_amount: Optional[str] = None
    card_use_count: Optional[str] = None
    card_use_period: Optional[str] = None
    charge_box_no: Optional[str] = None
    charge_box_plug_total: Optional[str] = None
    charge_box_type: Optional[str] = None
    charge_station_address: Optional[str] = None
    charge_station_area: Optional[str] = None
    charge_station_city: Optional[str] = None
    charge_station_no: Optional[str] = None
    charge_station_plug_total: Optional[str] = None
    charge_station_prov: Optional[str] = None
    charge_station_town: Optional[str] = None
    charge_type: Optional[str] = None
    deductible_amount: Optional[str] = None
    ext_info: Optional[str] = None
    factory_ins_end_time: Optional[str] = None
    game_account: Optional[str] = None
    game_account_client: Optional[str] = None
    game_account_client_id: Optional[str] = None
    game_id: Optional[str] = None
    game_name: Optional[str] = None
    game_trade_mode: Optional[str] = None
    lockable_device: Optional[str] = None
    pet_id: Optional[str] = None
    pet_type: Optional[str] = None
    pet_version: Optional[str] = None
    plug_no: Optional[str] = None
    vehicle: Optional[InsOpenVehicleDTO] = None
