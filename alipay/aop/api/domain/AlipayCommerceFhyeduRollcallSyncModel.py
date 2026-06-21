#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceFhyeduRollcallSyncModel(AlipayModel):
    attended_status: Optional[str] = None
    begin_time: Optional[str] = None
    class_name: Optional[str] = None
    class_room_name: Optional[str] = None
    consumed_quantity: Optional[str] = None
    consumed_unit: Optional[str] = None
    consumption_target_id: Optional[str] = None
    consumption_target_name: Optional[str] = None
    consumption_way: Optional[str] = None
    content: Optional[str] = None
    course_id: Optional[str] = None
    course_name: Optional[str] = None
    end_time: Optional[str] = None
    inst_id: Optional[str] = None
    memo: Optional[str] = None
    over_quantity: Optional[str] = None
    over_scheduled: Optional[str] = None
    over_unit: Optional[str] = None
    roll_call_id: Optional[str] = None
    roll_call_time: Optional[str] = None
    sched_id: Optional[str] = None
    student_id: Optional[str] = None
    teacher_name: Optional[str] = None
