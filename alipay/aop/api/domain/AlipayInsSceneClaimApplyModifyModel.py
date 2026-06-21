#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InsOpenAttachmentDTO import InsOpenAttachmentDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneClaimApplyModifyModel(AlipayModel):
    accident_address: Optional[str] = None
    accident_desc: Optional[str] = None
    accident_time: Optional[str] = None
    accident_type: Optional[str] = None
    accident_type_detail: Optional[str] = None
    apply_amout: Optional[str] = None
    attachment_submit_type: Optional[str] = None
    attachments: Optional[List[InsOpenAttachmentDTO]] = None
    claim_report_biz_info: Optional[str] = None
    claim_report_no: Optional[str] = None
    out_biz_no: Optional[str] = None
    partner_org_id: Optional[str] = None
