#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.JobIntentionDetail import JobIntentionDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustryJobInvitationSendModel(AlipayModel):
    invite_text: Optional[str] = None
    job_intention_list: Optional[List[JobIntentionDetail]] = None
    mobile: Optional[str] = None
    out_invitation_id: Optional[str] = None
    out_job_id: Optional[str] = None
