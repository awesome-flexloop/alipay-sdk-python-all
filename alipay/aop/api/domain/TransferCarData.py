#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CheckReportData import CheckReportData
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TransferCarData(AlipayModel):
    acid: Optional[str] = None
    activity_end_date: Optional[str] = None
    activity_start_date: Optional[str] = None
    attr_car_source_battery_owner_type: Optional[str] = None
    audit_full_date: Optional[str] = None
    auto_type: Optional[str] = None
    brand_name: Optional[str] = None
    brand_official_store: Optional[str] = None
    call_phone: Optional[str] = None
    car_color: Optional[str] = None
    car_desc: Optional[str] = None
    car_keys: Optional[str] = None
    car_online_date: Optional[str] = None
    car_source_type: Optional[str] = None
    car_tags: Optional[str] = None
    car_year: Optional[str] = None
    check_report_data: Optional[CheckReportData] = None
    city_code: Optional[str] = None
    displacement: Optional[str] = None
    drive_distance: Optional[str] = None
    emission_standard: Optional[str] = None
    fuel_type: Optional[str] = None
    full_img_url: Optional[str] = None
    highlights: Optional[str] = None
    images_url: Optional[str] = None
    insurance_full_date: Optional[str] = None
    isv_update_date: Optional[str] = None
    license_full_date: Optional[str] = None
    operation_type: Optional[str] = None
    out_id: Optional[str] = None
    price: Optional[str] = None
    product_date: Optional[str] = None
    seats: Optional[str] = None
    series_name: Optional[str] = None
    title: Optional[str] = None
    transfer_count: Optional[str] = None
    transfer_date: Optional[str] = None
    transmission_type: Optional[str] = None
    vehicle_display_status: Optional[str] = None
    vehicle_video_url: Optional[str] = None
    vin: Optional[str] = None
