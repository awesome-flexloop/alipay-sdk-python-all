#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ContractManagerAttachmentsSyncrequest import ContractManagerAttachmentsSyncrequest
from alipay.aop.api.domain.ContractManagerParticipantsSyncRequest import ContractManagerParticipantsSyncRequest
from alipay.aop.api.domain.ContractManagerSignDocsRequest import ContractManagerSignDocsRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ContractManagerProcessSyncRequest(AlipayModel):
    abstract_content: Optional[str] = None
    attachments: Optional[List[ContractManagerAttachmentsSyncrequest]] = None
    business_scene: Optional[str] = None
    contract_deadline_time: Optional[str] = None
    flow_end_time: Optional[str] = None
    flow_id: Optional[str] = None
    flow_start_time: Optional[str] = None
    flow_status: Optional[str] = None
    flow_type: Optional[str] = None
    merchant_id: Optional[str] = None
    participants: Optional[List[ContractManagerParticipantsSyncRequest]] = None
    sign_deadline_time: Optional[str] = None
    sign_docs: Optional[List[ContractManagerSignDocsRequest]] = None
    tags: Optional[str] = None
