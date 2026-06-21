#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OpenApiCommentDTO import OpenApiCommentDTO
from alipay.aop.api.domain.OpenApiContractCoordinatorDTO import OpenApiContractCoordinatorDTO
from alipay.aop.api.domain.OpenApiContractFileDTO import OpenApiContractFileDTO
from alipay.aop.api.domain.OpenApiContractFileSaDTO import OpenApiContractFileSaDTO
from alipay.aop.api.domain.OpenApiMatterCommentDTO import OpenApiMatterCommentDTO
from alipay.aop.api.domain.OpenApiPartnerSaDTO import OpenApiPartnerSaDTO
from alipay.aop.api.domain.OpenApiPersonSaDTO import OpenApiPersonSaDTO
from alipay.aop.api.domain.OpenApiRelateMatterDTO import OpenApiRelateMatterDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenApiContractMatterDetailDTO(AlipayModel):
    applicant: Optional[OpenApiPersonSaDTO] = None
    apply_end_time: Optional[str] = None
    apply_start_time: Optional[str] = None
    biz_status: Optional[str] = None
    business_id: Optional[str] = None
    business_line: Optional[str] = None
    comment: Optional[str] = None
    confirm_comment_list: Optional[List[OpenApiCommentDTO]] = None
    contract_attach_list: Optional[List[OpenApiContractFileSaDTO]] = None
    contract_code: Optional[str] = None
    contract_coordinator_list: Optional[List[OpenApiContractCoordinatorDTO]] = None
    contract_create_time: Optional[str] = None
    contract_doc_list: Optional[List[OpenApiContractFileSaDTO]] = None
    contract_file_results: Optional[List[OpenApiContractFileDTO]] = None
    contract_name: Optional[str] = None
    contract_partner_a_dto_list: Optional[List[OpenApiPartnerSaDTO]] = None
    contract_partner_b_dto_list: Optional[List[OpenApiPartnerSaDTO]] = None
    contract_sign_type: Optional[str] = None
    contract_template_code: Optional[str] = None
    detail_url: Optional[str] = None
    effect_time: Optional[str] = None
    expire_time: Optional[str] = None
    finance_people: Optional[List[OpenApiPersonSaDTO]] = None
    is_template: Optional[str] = None
    legal_people: Optional[List[OpenApiPersonSaDTO]] = None
    matter_attachment_results: Optional[List[OpenApiContractFileDTO]] = None
    matter_code: Optional[str] = None
    matter_comment_list: Optional[List[OpenApiMatterCommentDTO]] = None
    number: Optional[str] = None
    origin_biz_status: Optional[str] = None
    owners: Optional[List[OpenApiPersonSaDTO]] = None
    relate_matter_list: Optional[List[OpenApiRelateMatterDTO]] = None
    show_biz_status: Optional[str] = None
    source_system_id: Optional[str] = None
    tenant: Optional[str] = None
