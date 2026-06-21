#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CallDetail(AlipayModel):
    additional_broker: Optional[str] = None
    agent_ids: Optional[str] = None
    agent_names: Optional[str] = None
    broker: Optional[str] = None
    call_duration: Optional[str] = None
    called_number: Optional[str] = None
    callee_location: Optional[str] = None
    caller_location: Optional[str] = None
    calling_number: Optional[str] = None
    contact_disposition: Optional[str] = None
    contact_id: Optional[str] = None
    contact_type: Optional[str] = None
    early_media_state: Optional[str] = None
    established_time: Optional[str] = None
    instance_id: Optional[str] = None
    ivr_time: Optional[str] = None
    queue_time: Optional[str] = None
    recording_duration: Optional[str] = None
    recording_ready: Optional[str] = None
    release_initiator: Optional[str] = None
    release_reason: Optional[str] = None
    release_time: Optional[str] = None
    ring_time: Optional[str] = None
    satisfaction_description: Optional[str] = None
    satisfaction_index: Optional[str] = None
    satisfaction_survey_channel: Optional[str] = None
    satisfaction_survey_offered: Optional[str] = None
    skill_group_ids: Optional[str] = None
    skill_group_names: Optional[str] = None
    start_time: Optional[str] = None
    wait_time: Optional[str] = None
