#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipmcProcessInstanceOpenMqDTO(AlipayModel):
    app_key: Optional[str] = None
    business_id: Optional[str] = None
    create_time: Optional[str] = None
    deleted_flag: Optional[str] = None
    dynamic_process_flag: Optional[str] = None
    finish_time: Optional[str] = None
    id: Optional[str] = None
    modify_time: Optional[str] = None
    originator_id: Optional[str] = None
    originator_job: Optional[str] = None
    out_result: Optional[str] = None
    parent_process_instance_id: Optional[str] = None
    process_code: Optional[str] = None
    process_id: Optional[str] = None
    process_instance_id: Optional[str] = None
    process_instance_status: Optional[str] = None
    process_version: Optional[str] = None
    root_parent_process_instance_id: Optional[str] = None
    super_process_instance_id: Optional[str] = None
    title: Optional[str] = None
    title_en: Optional[str] = None
    url_card_flag: Optional[str] = None
