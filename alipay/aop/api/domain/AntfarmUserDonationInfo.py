#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AntfarmUserDonationRecord import AntfarmUserDonationRecord
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntfarmUserDonationInfo(AlipayModel):
    donation_record_list: Optional[List[AntfarmUserDonationRecord]] = None
    donation_target_id: Optional[str] = None
    donation_target_name: Optional[str] = None
    project_id: Optional[str] = None
    project_name: Optional[str] = None
