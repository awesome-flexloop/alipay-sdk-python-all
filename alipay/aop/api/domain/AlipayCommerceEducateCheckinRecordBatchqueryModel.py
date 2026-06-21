#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateCheckinRecordBatchqueryModel(AlipayModel):
    check_in_end_time: Optional[str] = None
    check_in_result: Optional[str] = None
    check_in_start_time: Optional[str] = None
    check_in_status: Optional[str] = None
    check_in_type: Optional[str] = None
    course_id_list: Optional[str] = None
    employee_no: Optional[str] = None
    inst_id: Optional[str] = None
    name: Optional[str] = None
    node_id_list: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    place_id_list: Optional[str] = None
    teacher_roster_id: Optional[str] = None
