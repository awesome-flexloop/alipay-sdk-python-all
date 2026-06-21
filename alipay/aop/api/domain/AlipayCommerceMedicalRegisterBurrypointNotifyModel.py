#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalRegisterBurrypointNotifyModel(AlipayModel):
    alipay_user_id: Optional[str] = None
    burry_point_error_msg: Optional[str] = None
    burry_point_type: Optional[str] = None
    burrypoint_prop: Optional[str] = None
    channel: Optional[str] = None
    isv_code: Optional[str] = None
    isv_doc_name: Optional[str] = None
    isv_doc_no: Optional[str] = None
    isv_hos_dept_name: Optional[str] = None
    isv_hos_dept_no: Optional[str] = None
    isv_hos_name: Optional[str] = None
    isv_hos_no: Optional[str] = None
    number_id: Optional[str] = None
    open_id: Optional[str] = None
    order_prop: Optional[str] = None
    platform_code: Optional[str] = None
    register_date: Optional[str] = None
    register_id: Optional[str] = None
    request_id: Optional[str] = None
    scene_code: Optional[str] = None
    sub_scene_code: Optional[str] = None
